//
//  lower+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias lowerCoreDataPropertiesSet = NSSet

extension lower {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<lower> {
        return NSFetchRequest<lower>(entityName: "lower")
    }

    @NSManaged public var a: String?

}

extension lower : Identifiable {

}
