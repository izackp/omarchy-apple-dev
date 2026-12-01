//
//  日本+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias 日本CoreDataPropertiesSet = NSSet

extension 日本 {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<日本> {
        return NSFetchRequest<日本>(entityName: "日本")
    }

    @NSManaged public var x: String?

}

extension 日本 : Identifiable {

}
