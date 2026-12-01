//
//  Modc+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias ModcCoreDataPropertiesSet = NSSet

extension Modc {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<Modc> {
        return NSFetchRequest<Modc>(entityName: "Modc")
    }

    @NSManaged public var n: String?
    @NSManaged public var k: Kid?

}

extension Modc : Identifiable {

}
