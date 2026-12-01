//
//  With2+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias With2CoreDataPropertiesSet = NSSet

extension With2 {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<With2> {
        return NSFetchRequest<With2>(entityName: "With2")
    }

    @NSManaged public var a: String?

}

extension With2 : Identifiable {

}
