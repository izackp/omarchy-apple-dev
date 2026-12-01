//
//  Thing+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias ThingCoreDataPropertiesSet = NSSet

extension Thing {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<Thing> {
        return NSFetchRequest<Thing>(entityName: "Thing")
    }

    @NSManaged public var count: UUID?
    @NSManaged public var a4: URL?
    @NSManaged public var delta: Double
    @NSManaged public var x: Int16

}
