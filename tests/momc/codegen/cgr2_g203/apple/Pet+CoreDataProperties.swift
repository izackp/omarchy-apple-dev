//
//  Pet+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData
import Mm

public typealias PetCoreDataPropertiesSet = NSSet

extension Pet {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<Pet> {
        return NSFetchRequest<Pet>(entityName: "Pet")
    }

    @NSManaged public var delta: NSNumber?
    @NSManaged public var owner2: NSNumber?
    @NSManaged public var alpha: NSNumber?
    @NSManaged public var a8: String?
    @NSManaged public var tags1: NSNumber?
    @NSManaged public var gamma: UUID?
    @NSManaged public var items: Pet?

}

extension Pet : Identifiable {

}
